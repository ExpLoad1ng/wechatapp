package com.controller;

import java.math.BigDecimal;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Calendar;
import java.util.Map;
import java.util.HashMap;
import java.util.Iterator;
import java.util.Date;
import java.util.List;
import javax.servlet.http.HttpServletRequest;

import com.utils.ValidatorUtils;
import org.apache.commons.lang3.StringUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.format.annotation.DateTimeFormat;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import com.baomidou.mybatisplus.mapper.EntityWrapper;
import com.baomidou.mybatisplus.mapper.Wrapper;
import com.annotation.IgnoreAuth;

import com.entity.DiscussyonghugonglveEntity;
import com.entity.view.DiscussyonghugonglveView;

import com.service.DiscussyonghugonglveService;
import com.service.TokenService;
import com.utils.PageUtils;
import com.utils.R;
import com.utils.MD5Util;
import com.utils.MPUtil;
import com.utils.CommonUtil;
import java.io.IOException;

/**
 * 用户攻略评论表
 * 后端接口
 * @author 
 * @email 
 * @date 2030-02-11 16:46:56
 */
@RestController
@RequestMapping("/discussyonghugonglve")
public class DiscussyonghugonglveController {
    @Autowired
    private DiscussyonghugonglveService discussyonghugonglveService;


    


    /**
     * 后端列表
     */
    @RequestMapping("/page")
    public R page(@RequestParam Map<String, Object> params,DiscussyonghugonglveEntity discussyonghugonglve,
		HttpServletRequest request){
        EntityWrapper<DiscussyonghugonglveEntity> ew = new EntityWrapper<DiscussyonghugonglveEntity>();

		PageUtils page = discussyonghugonglveService.queryPage(params, MPUtil.sort(MPUtil.between(MPUtil.likeOrEq(ew, discussyonghugonglve), params), params));

        return R.ok().put("data", page);
    }
    
    /**
     * 前端列表
     */
	@IgnoreAuth
    @RequestMapping("/list")
    public R list(@RequestParam Map<String, Object> params,DiscussyonghugonglveEntity discussyonghugonglve, 
		HttpServletRequest request){
        EntityWrapper<DiscussyonghugonglveEntity> ew = new EntityWrapper<DiscussyonghugonglveEntity>();

		PageUtils page = discussyonghugonglveService.queryPage(params, MPUtil.sort(MPUtil.between(MPUtil.likeOrEq(ew, discussyonghugonglve), params), params));
        return R.ok().put("data", page);
    }

	/**
     * 列表
     */
    @RequestMapping("/lists")
    public R list( DiscussyonghugonglveEntity discussyonghugonglve){
       	EntityWrapper<DiscussyonghugonglveEntity> ew = new EntityWrapper<DiscussyonghugonglveEntity>();
      	ew.allEq(MPUtil.allEQMapPre( discussyonghugonglve, "discussyonghugonglve")); 
        return R.ok().put("data", discussyonghugonglveService.selectListView(ew));
    }

	 /**
     * 查询
     */
    @RequestMapping("/query")
    public R query(DiscussyonghugonglveEntity discussyonghugonglve){
        EntityWrapper< DiscussyonghugonglveEntity> ew = new EntityWrapper< DiscussyonghugonglveEntity>();
 		ew.allEq(MPUtil.allEQMapPre( discussyonghugonglve, "discussyonghugonglve")); 
		DiscussyonghugonglveView discussyonghugonglveView =  discussyonghugonglveService.selectView(ew);
		return R.ok("查询用户攻略评论表成功").put("data", discussyonghugonglveView);
    }
	
    /**
     * 后端详情
     */
    @RequestMapping("/info/{id}")
    public R info(@PathVariable("id") Long id){
        DiscussyonghugonglveEntity discussyonghugonglve = discussyonghugonglveService.selectById(id);
        return R.ok().put("data", discussyonghugonglve);
    }

    /**
     * 前端详情
     */
	@IgnoreAuth
    @RequestMapping("/detail/{id}")
    public R detail(@PathVariable("id") Long id){
        DiscussyonghugonglveEntity discussyonghugonglve = discussyonghugonglveService.selectById(id);
        return R.ok().put("data", discussyonghugonglve);
    }
    



    /**
     * 后端保存
     */
    @RequestMapping("/save")
    public R save(@RequestBody DiscussyonghugonglveEntity discussyonghugonglve, HttpServletRequest request){
    	discussyonghugonglve.setId(new Date().getTime()+new Double(Math.floor(Math.random()*1000)).longValue());
    	//ValidatorUtils.validateEntity(discussyonghugonglve);
        discussyonghugonglveService.insert(discussyonghugonglve);
        return R.ok();
    }
    
    /**
     * 前端保存
     */
    @RequestMapping("/add")
    public R add(@RequestBody DiscussyonghugonglveEntity discussyonghugonglve, HttpServletRequest request){
    	discussyonghugonglve.setId(new Date().getTime()+new Double(Math.floor(Math.random()*1000)).longValue());
    	//ValidatorUtils.validateEntity(discussyonghugonglve);
        discussyonghugonglveService.insert(discussyonghugonglve);
        return R.ok();
    }



    /**
     * 修改
     */
    @RequestMapping("/update")
    @Transactional
    public R update(@RequestBody DiscussyonghugonglveEntity discussyonghugonglve, HttpServletRequest request){
        //ValidatorUtils.validateEntity(discussyonghugonglve);
        discussyonghugonglveService.updateById(discussyonghugonglve);//全部更新
        return R.ok();
    }


    

    /**
     * 删除
     */
    @RequestMapping("/delete")
    public R delete(@RequestBody Long[] ids){
        discussyonghugonglveService.deleteBatchIds(Arrays.asList(ids));
        return R.ok();
    }
    
    /**
     * 提醒接口
     */
	@RequestMapping("/remind/{columnName}/{type}")
	public R remindCount(@PathVariable("columnName") String columnName, HttpServletRequest request, 
						 @PathVariable("type") String type,@RequestParam Map<String, Object> map) {
		map.put("column", columnName);
		map.put("type", type);
		
		if(type.equals("2")) {
			SimpleDateFormat sdf = new SimpleDateFormat("yyyy-MM-dd");
			Calendar c = Calendar.getInstance();
			Date remindStartDate = null;
			Date remindEndDate = null;
			if(map.get("remindstart")!=null) {
				Integer remindStart = Integer.parseInt(map.get("remindstart").toString());
				c.setTime(new Date()); 
				c.add(Calendar.DAY_OF_MONTH,remindStart);
				remindStartDate = c.getTime();
				map.put("remindstart", sdf.format(remindStartDate));
			}
			if(map.get("remindend")!=null) {
				Integer remindEnd = Integer.parseInt(map.get("remindend").toString());
				c.setTime(new Date());
				c.add(Calendar.DAY_OF_MONTH,remindEnd);
				remindEndDate = c.getTime();
				map.put("remindend", sdf.format(remindEndDate));
			}
		}
		
		Wrapper<DiscussyonghugonglveEntity> wrapper = new EntityWrapper<DiscussyonghugonglveEntity>();
		if(map.get("remindstart")!=null) {
			wrapper.ge(columnName, map.get("remindstart"));
		}
		if(map.get("remindend")!=null) {
			wrapper.le(columnName, map.get("remindend"));
		}


		int count = discussyonghugonglveService.selectCount(wrapper);
		return R.ok().put("count", count);
	}
	









}

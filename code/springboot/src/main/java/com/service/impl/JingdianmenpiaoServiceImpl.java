package com.service.impl;

import org.springframework.stereotype.Service;
import java.util.Map;
import java.util.List;

import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.mapper.EntityWrapper;
import com.baomidou.mybatisplus.plugins.Page;
import com.baomidou.mybatisplus.service.impl.ServiceImpl;
import com.utils.PageUtils;
import com.utils.Query;


import com.dao.JingdianmenpiaoDao;
import com.entity.JingdianmenpiaoEntity;
import com.service.JingdianmenpiaoService;
import com.entity.vo.JingdianmenpiaoVO;
import com.entity.view.JingdianmenpiaoView;

@Service("jingdianmenpiaoService")
public class JingdianmenpiaoServiceImpl extends ServiceImpl<JingdianmenpiaoDao, JingdianmenpiaoEntity> implements JingdianmenpiaoService {
	
	
    @Override
    public PageUtils queryPage(Map<String, Object> params) {
        Page<JingdianmenpiaoEntity> page = this.selectPage(
                new Query<JingdianmenpiaoEntity>(params).getPage(),
                new EntityWrapper<JingdianmenpiaoEntity>()
        );
        return new PageUtils(page);
    }
    
    @Override
	public PageUtils queryPage(Map<String, Object> params, Wrapper<JingdianmenpiaoEntity> wrapper) {
		  Page<JingdianmenpiaoView> page =new Query<JingdianmenpiaoView>(params).getPage();
	        page.setRecords(baseMapper.selectListView(page,wrapper));
	    	PageUtils pageUtil = new PageUtils(page);
	    	return pageUtil;
 	}
    
    @Override
	public List<JingdianmenpiaoVO> selectListVO(Wrapper<JingdianmenpiaoEntity> wrapper) {
 		return baseMapper.selectListVO(wrapper);
	}
	
	@Override
	public JingdianmenpiaoVO selectVO(Wrapper<JingdianmenpiaoEntity> wrapper) {
 		return baseMapper.selectVO(wrapper);
	}
	
	@Override
	public List<JingdianmenpiaoView> selectListView(Wrapper<JingdianmenpiaoEntity> wrapper) {
		return baseMapper.selectListView(wrapper);
	}

	@Override
	public JingdianmenpiaoView selectView(Wrapper<JingdianmenpiaoEntity> wrapper) {
		return baseMapper.selectView(wrapper);
	}

    @Override
    public List<Map<String, Object>> selectValue(Map<String, Object> params, Wrapper<JingdianmenpiaoEntity> wrapper) {
        return baseMapper.selectValue(params, wrapper);
    }

    @Override
    public List<Map<String, Object>> selectTimeStatValue(Map<String, Object> params, Wrapper<JingdianmenpiaoEntity> wrapper) {
        return baseMapper.selectTimeStatValue(params, wrapper);
    }

    @Override
    public List<Map<String, Object>> selectGroup(Map<String, Object> params, Wrapper<JingdianmenpiaoEntity> wrapper) {
        return baseMapper.selectGroup(params, wrapper);
    }




}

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


import com.dao.LvyouyoujiDao;
import com.entity.LvyouyoujiEntity;
import com.service.LvyouyoujiService;
import com.entity.vo.LvyouyoujiVO;
import com.entity.view.LvyouyoujiView;

@Service("lvyouyoujiService")
public class LvyouyoujiServiceImpl extends ServiceImpl<LvyouyoujiDao, LvyouyoujiEntity> implements LvyouyoujiService {
	
	
    @Override
    public PageUtils queryPage(Map<String, Object> params) {
        Page<LvyouyoujiEntity> page = this.selectPage(
                new Query<LvyouyoujiEntity>(params).getPage(),
                new EntityWrapper<LvyouyoujiEntity>()
        );
        return new PageUtils(page);
    }
    
    @Override
	public PageUtils queryPage(Map<String, Object> params, Wrapper<LvyouyoujiEntity> wrapper) {
		  Page<LvyouyoujiView> page =new Query<LvyouyoujiView>(params).getPage();
	        page.setRecords(baseMapper.selectListView(page,wrapper));
	    	PageUtils pageUtil = new PageUtils(page);
	    	return pageUtil;
 	}
    
    @Override
	public List<LvyouyoujiVO> selectListVO(Wrapper<LvyouyoujiEntity> wrapper) {
 		return baseMapper.selectListVO(wrapper);
	}
	
	@Override
	public LvyouyoujiVO selectVO(Wrapper<LvyouyoujiEntity> wrapper) {
 		return baseMapper.selectVO(wrapper);
	}
	
	@Override
	public List<LvyouyoujiView> selectListView(Wrapper<LvyouyoujiEntity> wrapper) {
		return baseMapper.selectListView(wrapper);
	}

	@Override
	public LvyouyoujiView selectView(Wrapper<LvyouyoujiEntity> wrapper) {
		return baseMapper.selectView(wrapper);
	}


}
